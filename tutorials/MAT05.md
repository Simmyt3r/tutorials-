# MAT05: Sampling, Uncertainty, Numerical Rounding and Reproducibility

**Module ID:** MAT05  
**Track / level:** Applied Mathematics · Level 4 core  
**Prerequisites:** [MAT04](MAT04.md), [F04](F04.md)  
**Practical outcome:** Report a tiny sample honestly, check rounding effects and separate sample descriptions from population claims.  
**Time:** 3–5 hours teaching + guided + independent practice.  
**Primary tool:** Calculator, paper or Python standard library  
**Cost/access:** No paid tool required. Paper and offline alternatives are legitimate learning routes.  
**Status:** Authored Markdown; not independently novice-validated or tested on physical or third-party hardware/software.  
**Last tool execution:** Not yet tested for this lesson.

## 1. Why this matters: start with a familiar situation

A shop calculation, data table or AI model becomes easier to reason about when learners can see the numbers, the units and the assumptions before running software.

**Show the finished result first:** Four fake times average 13 min and range 6; adding 80 increases mean to 26.4 min. This demonstrates sensitivity, not real-world service performance.

## 2. By the end, demonstrate these skills

1. Explain the problem and the new terms with familiar examples.
2. Complete the worked exercise in the stated safe environment.
3. Check the expected result with another calculation, tracing or diagram.
4. Complete a second, different-data example without copying.
5. Describe uncertainty, safety/privacy limits and unperformed verification honestly.

**Prerequisite recovery:** Return to [MAT04](MAT04.md), [F04](F04.md) if the examples feel unfamiliar. The graph is a dependency plan, not evidence of learner readiness.

## 3. Process diagram and text alternative

~~~mermaid
flowchart LR
  A["Define source and sample"]
  B["Check missing values"]
  C["Calculate summary"]
  D["Test outlier impact"]
  E["Inspect numerical precision"]
  F["Report limitations"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text equivalent:** 1. Define source and sample; 2. Check missing values; 3. Calculate summary; 4. Test outlier impact; 5. Inspect numerical precision; 6. Report limitations. In an offline classroom draw the labelled boxes and describe the arrows aloud or in writing. Do not depend on colour to convey logic.

## 4. Vocabulary without assumed knowledge

| Term | Plain English | Everyday example |
| --- | --- | --- |
| Sample mean | Average of observed rows | (10+12+14+16)/4 |
| Range | Maximum minus minimum | 16−10 |
| Roundoff | Finite representation error | Binary 0.1 |
| Reproducibility | Repeat with same inputs/rules | Store source CSV and method |

**Quick check before proceeding:** Explain two of the table's terms from memory, then describe where one of them appears in the example.

## 5. Prepare a reproducible and safe practice workspace

- Use **Calculator, paper or Python standard library**. If the named tool is unavailable, start with paper or an ordinary text editor, and mark named-tool operations **NOT RUN**.
- Write `PRACTICE / SYNTHETIC DATA` at the top of your worksheet. Do not use private student, patient, staff or location records.
- Record software versions only if genuinely observed. No real device or web action is claimed here.
- **Safety boundary:** Avoid turning synthetic examples into empirical policy, student performance or medical claims.

## 6. Guided lesson: I do, we do, you do

**Expected result:** Four fake times average 13 min and range 6; adding 80 increases mean to 26.4 min. This demonstrates sensitivity, not real-world service performance.

1. Invent four waiting times in minutes: 10,12,14,16. Label them synthetic rather than real service data.

2. Calculate n=4, sum=52, mean=13 min and range 6 min.

3. Add fifth illustrative time 80; mean now (52+80)/5=26.4 min, showing sensitivity to an extreme value.

4. Explain why the new value should not be dropped merely for looking unusual; investigate measurement and inclusion rule first.

5. Distinguish the sample mean from a known population mean; these five invented rows do not represent a whole city.

6. Compare fractional arithmetic 0.1+0.2 with expected mathematical decimal 0.3; binary floating-point can display tiny differences.

7. Use tolerance checks rather than assuming every decimal should compare exactly in numerical code; define acceptable tolerance for context.

8. Document units, row provenance, any exclusion, calculation formula and software version only if actually run.

9. Create a reproducibility table containing input rows, transformation and expected output.

10. Write two limitation statements: small/nonrandom example and uncertainty about generalization; no confidence interval is asserted.



### Guided variation and checkpoint

Repeat one calculation or rule with one input changed by the instructor. Before checking the answer, predict whether the output should increase, decrease, remain unchanged or be flagged invalid. Explain *why*, using units or states rather than guessing.

## 7. Independent assignment

**New task:** Synthetic times 5,10,10,15; add 60 as outlier. Compute means before and after, medians before and after, and explain why these do not predict future customers.

**Deliver:** A labelled diagram or decision table, input record, step-by-step arithmetic or pseudocode, expected output, at least two boundary/invalid cases, a limitations paragraph and an honest evidence log. A paper route can demonstrate concept mastery but not physical device competence.

## 8. Model solution and verification key

Before: mean 10, median 10. After: sum100/5=20, median 10. Change in mean does not establish population trend.

**Guided-work check:** Four fake times average 13 min and range 6; adding 80 increases mean to 26.4 min. This demonstrates sensitivity, not real-world service performance.

**Error cases:** If a variable has the wrong unit, an input is missing, or the physical/device limitations are unknown, write **UNKNOWN/ERROR** as appropriate instead of silently substituting zero. Ask a peer to independently redo the arithmetic before considering it validated.

## 9. Troubleshooting and recovery

| Problem | Why it matters | Safe recovery |
| --- | --- | --- |
| Wrong units or meaning | Mathematically correct output may represent wrong thing | Rewrite definition, units and input table |
| Unexpected answer | Calculation, state or source may be wrong | Recalculate smallest case, check each transformation |
| Missing measurement | Missing is not zero or 'safe' | Flag unknown, do not make confident real-world claim |
| Tool unavailable | Cannot demonstrate named tool operation | Use paper path and mark tool execution NOT RUN |
| Unsafe or unauthorized hardware | Physical/electrical injury or privacy risk | Stop immediately; refer to trained responsible person |

**Lesson-specific limit:** Avoid turning synthetic examples into empirical policy, student performance or medical claims.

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
**Reference for deeper, currently verified training:** https://docs.python.org/3/tutorial/floatingpoint.html

**Publication boundary:** This lesson is authored written material. Classroom trials, software-version execution, hardware validation and data-based operational effectiveness were NOT performed in this authoring session.
