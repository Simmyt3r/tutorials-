# MAT-T02: Desmos: Explore Linear Functions and Graph Interpretation

**Module ID:** MAT-T02  
**Track:** Applied Mathematics Practical Tools  
**Audience:** Novice learners who completed the linked conceptual prerequisites or demonstrated equivalent skills  
**Prerequisite lessons:** [MAT01](MAT01.md), [MAT02](MAT02.md)  
**Estimated learning time:** 3–5 hours  
**One-tool focus:** Desmos Graphing Calculator  
**Availability/cost:** Use permitted/free access only where supported; interface, features and requirements vary by version. Do not claim a vendor-specific menu was verified here.  
**Status:** Standalone authored Markdown. Live named-tool operation, accessibility testing and novice classroom verification remain **NOT RUN**.  
**Practice rules:** Synthetic data; no private student, financial or customer content.

## 1. Why this is worth learning

A print shop's total cost includes a fixed service fee and a charge per page. A graph helps learners distinguish the starting cost from how fast total cost grows, without pretending estimates are real invoices.

**Finished outcome:** You will prepare the artifact described in the example, perform or trace a changed-data exercise, and record whether each expected result was actually observed. Software test records may say PASS, FAIL or NOT RUN but cannot be filled with invented observations.

## 2. Observable learning outcomes

By the end, learners should be able to identify the tool's purpose and its five essential concepts, perform a bounded guided workflow on a permitted device, independently adapt the task to new values, diagnose at least one common failure, and explain a safe alternative when the tool cannot be accessed.

## 3. Flowchart and accessible explanation

~~~mermaid
flowchart TD
 A[State fictional cost rule]-->B[Calculate 3 points by hand]
 B-->C[Enter y=40x+300]
 C-->D[Check intercept and slope]
 D-->E[Constrain to x>=0]
 E-->F[Change rate and recheck]
~~~

**Text alternative:** The named stages run in the direction of the arrows. Any diamond represents a check; learners must identify what happens after both acceptable and unacceptable outcomes. If the tool is unavailable, document this same procedure on paper instead of pretending that its controls were used.

## 4. New vocabulary

| Term | Meaning |
| --- | --- |
| Variable | Quantity whose value changes |
| Function | Rule mapping an input to an output |
| Slope | Change in output for a one-unit input increase |
| Intercept | Output when x equals zero |
| Domain | Allowed input values |
| Plot | Graph of possible input/output pairs |

**Quick check:** Explain two terms using the sample below, without repeating the definition.

## 5. Set up a safe practice environment

Use only an account, device or classroom environment you own or have permission to operate. Create `mat-t02-practice` for safely storing evidence, source files or notes. Confirm applicable system requirements and price/access limits from the official guidance before signing in or installing. Never upload confidential student work, patient information, real financial records, authentication tokens or personal photographs. If a full device/software workflow is not possible, use the printed route in section 15.

## 6. Guided example with real inputs and expected results

**Fictional bound-document cost:** C(x)=40x+300 NGN, where x is pages and x is a nonnegative whole number.

| Pages | Formula | Expected cost |
| ---: | --- | ---: |
| 0 | 40(0)+300 | ₦300 |
| 5 | 40(5)+300 | ₦500 |
| 10 | 40(10)+300 | ₦700 |

An idealized straight line connects mathematical values; actual orders use integer page counts, not 5.5 pages.

**Before attempting:** Write down what the exact output should be and how you would distinguish a successful run from a copied expected result.

## 7. Follow along, step by step

1. Open an authorized Desmos graphing calculator in a supported browser or use a supplied graph-paper grid. Check access/cost requirements on the current platform.

2. Explain the real-world story: fictional fixed binding fee ₦300, variable per-page ₦40.

3. Calculate costs for 0, 5 and 10 pages on paper *before* entering a graph.

4. Enter `y=40x+300` into a new Desmos expression. Identify the vertical intercept at 300 and slope 40.

5. Adjust the visible graph window so x=0 through x=15 and y=0 through y=1000 are readable. Record actual axes and units.

6. Use a table or plotted points (0,300), (5,500), (10,700) to verify the line on-screen when possible.

7. Explain that page count must be nonnegative integers and that a continuous graph is only a visualization. Never treat x=-5 as a real print order.

8. Change fixed fee from 300 to 400; predict new C(5)=600 before typing `y=40x+400` in a separate expression.

9. Compare the lines and say which one moved upward and why the slope stayed the same.

10. Change page price from ₦40 to ₦50 in the new expression; predict C(10)=₦900 with ₦400 fixed fee.

11. Save graph or screenshot only if the authorized product permits; otherwise make a labelled hand-drawn graph and record Desmos operations NOT RUN.

**Test-evidence table (complete only after actual work):**

| Test | Expected result | Observed result | Honest status |
| --- | --- | --- | --- |
| Preparation | Authorized environment, synthetic inputs | Record only if attempted | PASS / FAIL / NOT RUN |
| Example | Result described in section 6 | Record only if attempted | PASS / FAIL / NOT RUN |
| Changed-data case | Recalculated or revised outcome | Record only if attempted | PASS / FAIL / NOT RUN |
| Save/reopen or clean finish | Inspectable artifact and no privacy exposure | Record only if attempted | PASS / FAIL / NOT RUN |

## 8. Guided variation

Compare `y=30x+200` and `y=50x+100`. Calculate both at x=5 (₦350 each) and explain why the lines cross there.

Predict the result first. Do the exercise on your own copy. Compare actual output with your prediction and explain a discrepancy rather than hiding it.

## 9. Independent assessment

Graph a fictional delivery service cost D(n)=150+25n for 0–12 items. Calculate D(0)=150, D(4)=250 and D(12)=450; identify slope and intercept, annotate permitted domain, and state an explicit limitation.

**Submission:** Source file or authorised working artifact, a clear text explanation of any diagram, an independent exercise with changed sample data, error recovery notes, and a test table separating expected from observed.

## 10. Model answer and checking guidance

For C=40x+300, slope=40 NGN/page and intercept=300 NGN. At x=5 C=500. With fixed fee 400 and rate 50, C(10)=900. For D(n)=150+25n, outcomes are 150, 250, 450.

Independent software results must be demonstrated in the stated environment; a correct paper calculation or well-written message does not verify vendor-software proficiency.

## 11. Frequent mistakes and recovery

| Problem | Cause | Safe corrective step |
| --- | --- | --- |
| Line not visible | Viewing window excludes values | Adjust axes to include x 0–15 and y 0–1000. |
| Wrong x meaning | Axes not labelled | Write pages/items and NGN units beside graph. |
| Interpreting negative counts | Continuous math model exceeds real domain | State x nonnegative whole number. |
| Graph not saved | Account/version differences | Record hand graph and NOT RUN for software save. |

Review [MAT01](MAT01.md), [MAT02](MAT02.md) when a foundational concept is missing. Avoid unauthorized workarounds for account or installation restrictions.

## 12. Five questions with model answers

1. **What does slope 40 mean?** Each additional page adds ₦40.

2. **What does intercept 300 mean?** Fixed charge at zero pages in this model.

3. **What is C(5)?** ₦500.

4. **Can an order have -3 pages?** No.

5. **Do two intersecting lines have equal cost at intersection?** Yes.

## 13. Community mini-project

A fictional Nigerian community training centre wants to use this technique. Create a fresh version with different figures, file names or task dates, and explain one user need, one accessibility barrier, one privacy control and three observable success checks. Never use real identities without valid permission.

## 14. Practical grading rubric (30 points)

| Criterion | Marks |
| --- | ---: |
| Vocabulary and purpose explained | 5 |
| Safe tool/access preparation | 5 |
| Guided example completed or transparently simulated | 5 |
| Independent changed-data case | 5 |
| Verified results and troubleshooting | 5 |
| Accessible, privacy-safe handover | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30; any material privacy or safety violation blocks sign-off. A learner with only paper evidence may meet a conceptual checkpoint but cannot receive a verified tool-practice badge.

## 15. Low-bandwidth and accessible alternative

Draw axes on graph paper using 1 square = 1 page and 1 square = ₦50 or an appropriate scale; plot the three values and label domain.

Use readable written alternatives to any diagrams and permit oral or assistive explanation. Check competence against the task rather than the learner's accent, disability or device ownership.

## 16. Next learning step and editorial verification

**Authored prerequisites:** [MAT01](MAT01.md), [MAT02](MAT02.md)  
**Official vendor/resource guidance:** https://help.desmos.com/hc/en-us/categories/4405301073037-Graphing-Calculator  
**Curriculum map:** [Tutorial graph](../tutorial%20graph.md) · **Checklist:** [TODO](../TODO.md)

- [x] Complete sample, diagram, guided steps, practice variation, assessment, answers and safety guidance written.
- [ ] Executed on an actual named tool/version and checked for interface differences.
- [ ] Novice classroom run-through and independent accessibility evaluation.
- [ ] Formal course/content reviewer sign-off.

**Verification boundary:** This document is written educational material, not a claim of real software execution.
