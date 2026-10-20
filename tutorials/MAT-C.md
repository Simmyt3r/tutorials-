# MAT-C: Capstone: Explain a Numerical Model by Hand and in a Notebook

**Module ID:** MAT-C  
**Track / level:** Applied Mathematics · Level 4 capstone  
**Prerequisites:** [MAT01](MAT01.md), [MAT02](MAT02.md), [MAT03](MAT03.md), [MAT04](MAT04.md), [MAT05](MAT05.md)  
**Practical outcome:** Build a reproducible numerical mini-study containing a function, vector, probability table, gradient update and uncertainty note.  
**Time:** 3–5 hours teaching + guided + independent practice, plus capstone project time.  
**Primary tool:** Paper/Markdown and optional local Python 3 notebook or calculator  
**Cost/access:** No paid tool required. Paper and offline alternatives are legitimate learning routes.  
**Status:** Authored Markdown; not independently novice-validated or tested on physical or third-party hardware/software.  
**Last tool execution:** Not yet tested for this lesson.

## 1. Why this matters: start with a familiar situation

A shop calculation, data table or AI model becomes easier to reason about when learners can see the numbers, the units and the assumptions before running software.

**Show the finished result first:** Costs 420 and 500; matrix result [380,940]; P(pass|trained)=6/8=75%; gradient update x=0.6, new f=5.76; fake mean=13 minutes.

## 2. By the end, demonstrate these skills

1. Explain the problem and the new terms with familiar examples.
2. Complete the worked exercise in the stated safe environment.
3. Check the expected result with another calculation, tracing or diagram.
4. Complete a second, different-data example without copying.
5. Describe uncertainty, safety/privacy limits and unperformed verification honestly.

**Prerequisite recovery:** Return to [MAT01](MAT01.md), [MAT02](MAT02.md), [MAT03](MAT03.md), [MAT04](MAT04.md), [MAT05](MAT05.md) if the examples feel unfamiliar. The graph is a dependency plan, not evidence of learner readiness.

## 3. Process diagram and text alternative

~~~mermaid
flowchart LR
  A["Choose synthetic problem"]
  B["State equations and units"]
  C["Make dataset and table"]
  D["Calculate by hand"]
  E["Repeat in script/notebook"]
  F["Audit error and limitations"]
  A --> B
  B --> C
  C --> D
  D --> E
  E --> F
~~~

**Text equivalent:** 1. Choose synthetic problem; 2. State equations and units; 3. Make dataset and table; 4. Calculate by hand; 5. Repeat in script/notebook; 6. Audit error and limitations. In an offline classroom draw the labelled boxes and describe the arrows aloud or in writing. Do not depend on colour to convey logic.

## 4. Vocabulary without assumed knowledge

| Term | Plain English | Everyday example |
| --- | --- | --- |
| Model | Simplified mathematical relationship | Fixed plus variable cost |
| Sanity check | Independent reasonableness test | Mental arithmetic |
| Parameter | Configurable quantity | Fee per item |
| Notebook | Code and written explanations | Local .ipynb |

**Quick check before proceeding:** Explain two of the table's terms from memory, then describe where one of them appears in the example.

## 5. Prepare a reproducible and safe practice workspace

- Use **Paper/Markdown and optional local Python 3 notebook or calculator**. If the named tool is unavailable, start with paper or an ordinary text editor, and mark named-tool operations **NOT RUN**.
- Write `PRACTICE / SYNTHETIC DATA` at the top of your worksheet. Do not use private student, patient, staff or location records.
- Record software versions only if genuinely observed. No real device or web action is claimed here.
- **Safety boundary:** Never present toy probabilities as educational impact findings or invented calculations as real financial results.

## 6. Guided lesson: I do, we do, you do

**Expected result:** Costs 420 and 500; matrix result [380,940]; P(pass|trained)=6/8=75%; gradient update x=0.6, new f=5.76; fake mean=13 minutes.

1. Define fictional school print service with page rate ₦40 and fixed binding fee ₦300, C(x)=40x+300 for bound orders.

2. Compute C(3)=₦420 and C(5)=₦500 by hand; clearly state nonnegative integer domain x.

3. Make quantity rows [2,1] and [1,3], price column [40,300], and compute matrix product totals 380 and 940 naira.

4. Use separate invented trainee table: trained 6 pass 2 fail; other 1 pass 3 fail, calculate P(pass|trained)=75%.

5. Write toy objective f(x)=(x-3)² and show one update from x=0 with 0.1 to x=0.6 and f=5.76.

6. Inspect invented waiting times 10,12,14,16 with mean13 and note no population inference follows.

7. Write Markdown or notebook cells for input, assumptions, calculations, assertions, interpretation and limitations; no external datasets.

8. If running Python locally, assert C(3)==420 and manually cross-check the other outputs; report actual runtime version and PASS/FAIL state.

9. Explain missing values, outliers, float tolerance, unit errors and wrong conditioning denominator as five distinct failure modes.

10. Create data dictionary and a five-minute presentation using a clear diagram of input→math→checks→interpretation.

11. Repeat changed independent assignment before viewing answer key, document all unexecuted operations NOT RUN.



### Guided variation and checkpoint

Repeat one calculation or rule with one input changed by the instructor. Before checking the answer, predict whether the output should increase, decrease, remain unchanged or be flagged invalid. Explain *why*, using units or states rather than guessing.

## 7. Independent assignment

**New task:** For fictional printing C(x)=25x+100, calculate C(4), C(8), and matrix Q=[[2,1],[3,0]], p=[25,100]. Include fake conditional table with A 3 pass/1 fail and B 1 pass/3 fail; report P(pass|A).

**Deliver:** A labelled diagram or decision table, input record, step-by-step arithmetic or pseudocode, expected output, at least two boundary/invalid cases, a limitations paragraph and an honest evidence log. A paper route can demonstrate concept mastery but not physical device competence.

## 8. Model solution and verification key

C(4)=₦200,C(8)=₦300; matrix products ₦150 and ₦75; P(pass|A)=3/4=75%. State that different prices and populations are fictional.

**Guided-work check:** Costs 420 and 500; matrix result [380,940]; P(pass|trained)=6/8=75%; gradient update x=0.6, new f=5.76; fake mean=13 minutes.

**Error cases:** If a variable has the wrong unit, an input is missing, or the physical/device limitations are unknown, write **UNKNOWN/ERROR** as appropriate instead of silently substituting zero. Ask a peer to independently redo the arithmetic before considering it validated.

## 9. Troubleshooting and recovery

| Problem | Why it matters | Safe recovery |
| --- | --- | --- |
| Wrong units or meaning | Mathematically correct output may represent wrong thing | Rewrite definition, units and input table |
| Unexpected answer | Calculation, state or source may be wrong | Recalculate smallest case, check each transformation |
| Missing measurement | Missing is not zero or 'safe' | Flag unknown, do not make confident real-world claim |
| Tool unavailable | Cannot demonstrate named tool operation | Use paper path and mark tool execution NOT RUN |
| Unsafe or unauthorized hardware | Physical/electrical injury or privacy risk | Stop immediately; refer to trained responsible person |

**Lesson-specific limit:** Never present toy probabilities as educational impact findings or invented calculations as real financial results.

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
**Reference for deeper, currently verified training:** https://docs.python.org/3/library/statistics.html

**Publication boundary:** This lesson is authored written material. Classroom trials, software-version execution, hardware validation and data-based operational effectiveness were NOT performed in this authoring session.
