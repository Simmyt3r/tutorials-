# MAT04: Rates of Change, Derivatives and Optimization Intuition

**Module ID:** MAT04  
**Track / level:** Applied Mathematics · Level 4 core  
**Prerequisites:** [MAT03](MAT03.md), [MAT01](MAT01.md)  
**Practical outcome:** Estimate change in a simple squared-error function and explain how a small update can reduce that error.  
**Time:** 3–5 hours teaching + guided + independent practice.  
**Primary tool:** Graph paper and calculator; optional Python demo  
**Cost/access:** No paid tool required. Paper and offline alternatives are legitimate learning routes.  
**Status:** Authored Markdown; not independently novice-validated or tested on physical or third-party hardware/software.  
**Last tool execution:** Not yet tested for this lesson.

## 1. Why this matters: start with a familiar situation

A shop calculation, data table or AI model becomes easier to reason about when learners can see the numbers, the units and the assumptions before running software.

**Show the finished result first:** From x=0, gradient −6 and learning rate 0.1 give x=0.6. Error decreases from 9 to 5.76.

## 2. By the end, demonstrate these skills

1. Explain the problem and the new terms with familiar examples.
2. Complete the worked exercise in the stated safe environment.
3. Check the expected result with another calculation, tracing or diagram.
4. Complete a second, different-data example without copying.
5. Describe uncertainty, safety/privacy limits and unperformed verification honestly.

**Prerequisite recovery:** Return to [MAT03](MAT03.md), [MAT01](MAT01.md) if the examples feel unfamiliar. The graph is a dependency plan, not evidence of learner readiness.

## 3. Process diagram and text alternative

~~~mermaid
flowchart LR
  A["Sketch function"]
  B["Compare average slopes"]
  C["Explain derivative"]
  D["Compute gradient"]
  E["Update once"]
  F["Check error reduction"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text equivalent:** 1. Sketch function; 2. Compare average slopes; 3. Explain derivative; 4. Compute gradient; 5. Update once; 6. Check error reduction. In an offline classroom draw the labelled boxes and describe the arrows aloud or in writing. Do not depend on colour to convey logic.

## 4. Vocabulary without assumed knowledge

| Term | Plain English | Everyday example |
| --- | --- | --- |
| Rate of change | How output changes as input changes | Δcost/Δpages |
| Derivative | Instantaneous local change | d(x²)/dx=2x |
| Gradient | Direction/rate of increase | 2(x−3) |
| Learning rate | Update step fraction | 0.1 |

**Quick check before proceeding:** Explain two of the table's terms from memory, then describe where one of them appears in the example.

## 5. Prepare a reproducible and safe practice workspace

- Use **Graph paper and calculator; optional Python demo**. If the named tool is unavailable, start with paper or an ordinary text editor, and mark named-tool operations **NOT RUN**.
- Write `PRACTICE / SYNTHETIC DATA` at the top of your worksheet. Do not use private student, patient, staff or location records.
- Record software versions only if genuinely observed. No real device or web action is claimed here.
- **Safety boundary:** This is introductory calculus, not a validated machine-learning training/evaluation routine.

## 6. Guided lesson: I do, we do, you do

**Expected result:** From x=0, gradient −6 and learning rate 0.1 give x=0.6. Error decreases from 9 to 5.76.

1. Plot toy objective f(x)=(x-3)², where x is a trial parameter, not a real model or human score.

2. Calculate f(0)=9, f(1)=4, f(3)=0 and show lower values nearer 3.

3. Explain average slope from 0 to 1: (4−9)/(1−0)=−5; it describes interval, not derivative exactly at 0.

4. Use symbolic derivative f'(x)=2(x−3). At x=0 gradient is −6.

5. Apply a single gradient-descent update with learning rate 0.1: x_new=0−0.1×(−6)=0.6.

6. Evaluate f(0.6)=(−2.4)²=5.76, a reduction from 9; show arithmetic.

7. Describe how an overly large step could overshoot rather than converge and why update parameters matter.

8. Sketch arrows from starting x=0 toward minimum x=3, clearly labeling numerical vs directional movement.

9. Compare real AI optimization with this simplified one-parameter analogy; it does not capture all training instability.

10. Answer a boundary check: at x=3, f'=0 and one update leaves x unchanged.



### Guided variation and checkpoint

Repeat one calculation or rule with one input changed by the instructor. Before checking the answer, predict whether the output should increase, decrease, remain unchanged or be flagged invalid. Explain *why*, using units or states rather than guessing.

## 7. Independent assignment

**New task:** Start at x=5 with f(x)=(x−3)² and step size 0.1; compute gradient, new x and new f.

**Deliver:** A labelled diagram or decision table, input record, step-by-step arithmetic or pseudocode, expected output, at least two boundary/invalid cases, a limitations paragraph and an honest evidence log. A paper route can demonstrate concept mastery but not physical device competence.

## 8. Model solution and verification key

Gradient 2(5−3)=4. New x=5−0.1×4=4.6; new f=(1.6)²=2.56 vs initial 4.

**Guided-work check:** From x=0, gradient −6 and learning rate 0.1 give x=0.6. Error decreases from 9 to 5.76.

**Error cases:** If a variable has the wrong unit, an input is missing, or the physical/device limitations are unknown, write **UNKNOWN/ERROR** as appropriate instead of silently substituting zero. Ask a peer to independently redo the arithmetic before considering it validated.

## 9. Troubleshooting and recovery

| Problem | Why it matters | Safe recovery |
| --- | --- | --- |
| Wrong units or meaning | Mathematically correct output may represent wrong thing | Rewrite definition, units and input table |
| Unexpected answer | Calculation, state or source may be wrong | Recalculate smallest case, check each transformation |
| Missing measurement | Missing is not zero or 'safe' | Flag unknown, do not make confident real-world claim |
| Tool unavailable | Cannot demonstrate named tool operation | Use paper path and mark tool execution NOT RUN |
| Unsafe or unauthorized hardware | Physical/electrical injury or privacy risk | Stop immediately; refer to trained responsible person |

**Lesson-specific limit:** This is introductory calculus, not a validated machine-learning training/evaluation routine.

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
**Reference for deeper, currently verified training:** https://openstax.org/details/books/calculus-volume-1

**Publication boundary:** This lesson is authored written material. Classroom trials, software-version execution, hardware validation and data-based operational effectiveness were NOT performed in this authoring session.
