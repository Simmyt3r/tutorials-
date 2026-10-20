# MAT-T01: GeoGebra: Construct and Check Geometry with a Dynamic Diagram

**Module ID:** MAT-T01  
**Track:** Applied Mathematics Practical Tools  
**Audience:** Novice learners who completed the linked conceptual prerequisites or demonstrated equivalent skills  
**Prerequisite lessons:** [MAT01](MAT01.md), [F05](F05.md)  
**Estimated learning time:** 4–6 hours  
**One-tool focus:** GeoGebra Geometry  
**Availability/cost:** Use permitted/free access only where supported; interface, features and requirements vary by version. Do not claim a vendor-specific menu was verified here.  
**Status:** Standalone authored Markdown. Live named-tool operation, accessibility testing and novice classroom verification remain **NOT RUN**.  
**Practice rules:** Synthetic data; no private student, financial or customer content.

## 1. Why this is worth learning

A student copies a drawing of a triangle and assumes it is right-angled because it looks right. Dynamic geometry allows measurement and construction to test whether a claim stays true when points move.

**Finished outcome:** You will prepare the artifact described in the example, perform or trace a changed-data exercise, and record whether each expected result was actually observed. Software test records may say PASS, FAIL or NOT RUN but cannot be filled with invented observations.

## 2. Observable learning outcomes

By the end, learners should be able to identify the tool's purpose and its five essential concepts, perform a bounded guided workflow on a permitted device, independently adapt the task to new values, diagnose at least one common failure, and explain a safe alternative when the tool cannot be accessed.

## 3. Flowchart and accessible explanation

~~~mermaid
flowchart TD
 A[Make points A and B]-->B[Draw segment AB]
 B-->C[Construct perpendicular at A]
 C-->D[Place C on that line]
 D-->E[Connect AC and BC]
 E-->F{Angle A stays 90 when C moves?}
 F-->|No|G[Review construction]
 G-->C
 F-->|Yes|H[Record measurements and proof]
~~~

**Text alternative:** The named stages run in the direction of the arrows. Any diamond represents a check; learners must identify what happens after both acceptable and unacceptable outcomes. If the tool is unavailable, document this same procedure on paper instead of pretending that its controls were used.

## 4. New vocabulary

| Term | Meaning |
| --- | --- |
| Point | Position without area |
| Segment | Finite straight line between two points |
| Angle | Turn between two rays/segments |
| Perpendicular | Meeting at 90 degrees |
| Measurement | Numerical estimate computed from construction |
| Constraint | Relationship maintained by a construction |

**Quick check:** Explain two terms using the sample below, without repeating the definition.

## 5. Set up a safe practice environment

Use only an account, device or classroom environment you own or have permission to operate. Create `mat-t01-practice` for safely storing evidence, source files or notes. Confirm applicable system requirements and price/access limits from the official guidance before signing in or installing. Never upload confidential student work, patient information, real financial records, authentication tokens or personal photographs. If a full device/software workflow is not possible, use the printed route in section 15.

## 6. Guided example with real inputs and expected results

**Expected mathematical construction:** A=(0,0), B=(4,0), C=(0,3). Segment AB=4 units, AC=3 units, BC=5 units and angle BAC=90°. The Pythagorean check is 4²+3²=5², or 16+9=25.

**Before attempting:** Write down what the exact output should be and how you would distinguish a successful run from a copied expected result.

## 7. Follow along, step by step

1. Open an approved GeoGebra Geometry interface or supported application, noting that labels and menus may differ between versions. Do not assume a paid account is required.

2. Create a blank geometry workspace. Choose Point tool or input bar (if available) and place A at (0,0) and B at (4,0).

3. Use Segment tool to connect A and B; identify AB as the horizontal base with expected length 4.

4. Use Perpendicular Line at A through AB. This creates a constraint, not merely a visually approximate right angle.

5. Create C on that perpendicular at (0,3), or place on the perpendicular and adjust its position to show AC=3.

6. Connect A to C and B to C to form a closed triangle ABC.

7. Use distance/length measurement to check AB=4, AC=3 and BC=5; state actual readings only when software was opened.

8. Use the Angle tool to measure BAC. Expected 90°. Calculate 4²+3² by hand and compare with 5².

9. Move C *along the constructed perpendicular* while retaining its On Object relationship. The angle at A should remain 90° even when AC and BC change.

10. Now draw a second point off the perpendicular and explain why a visually similar triangle may not satisfy a 90° angle.

11. Save or export the constructed file only if the software permits on your device. Reopen and inspect constraints when actual operation occurs.

**Test-evidence table (complete only after actual work):**

| Test | Expected result | Observed result | Honest status |
| --- | --- | --- | --- |
| Preparation | Authorized environment, synthetic inputs | Record only if attempted | PASS / FAIL / NOT RUN |
| Example | Result described in section 6 | Record only if attempted | PASS / FAIL / NOT RUN |
| Changed-data case | Recalculated or revised outcome | Record only if attempted | PASS / FAIL / NOT RUN |
| Save/reopen or clean finish | Inspectable artifact and no privacy exposure | Record only if attempted | PASS / FAIL / NOT RUN |

## 8. Guided variation

Place C=(0,6) with A=(0,0), B=(8,0). Predict hypotenuse 10 using 8²+6²=100 and compare the drawing.

Predict the result first. Do the exercise on your own copy. Compare actual output with your prediction and explain a discrepancy rather than hiding it.

## 9. Independent assessment

Construct or draw a different right triangle with horizontal leg 5 and vertical leg 12. Find hypotenuse 13, label 90° angle, state how perpendicular construction differs from visual placement, and record expected/observed measurements.

**Submission:** Source file or authorised working artifact, a clear text explanation of any diagram, an independent exercise with changed sample data, error recovery notes, and a test table separating expected from observed.

## 10. Model answer and checking guidance

For A(0,0), B(4,0), C(0,3), hypotenuse is 5, angle A is 90°. For 8,6,10 and 5,12,13 the squared lengths match. Moving C on the perpendicular retains right angle but alters the other lengths.

Independent software results must be demonstrated in the stated environment; a correct paper calculation or well-written message does not verify vendor-software proficiency.

## 11. Frequent mistakes and recovery

| Problem | Cause | Safe corrective step |
| --- | --- | --- |
| Points move off perpendicular | C not constrained to line | Use Point on Object or rebuild using supported tool. |
| Measured angle not 90 | Wrong selected points/vertex | Select B-A-C with A as vertex. |
| Lengths differ | Coordinate or unit mismatch | Check input and geometric scale. |
| Toolbar differs | Version/platform changed | Refer to built-in tool names or follow current official help; paper proof remains valid. |

Review [MAT01](MAT01.md), [F05](F05.md) when a foundational concept is missing. Avoid unauthorized workarounds for account or installation restrictions.

## 12. Five questions with model answers

1. **What is perpendicular?** Meeting at 90°.

2. **What is the hypotenuse of 3-4 right triangle?** 5.

3. **Why use constraints?** Relationships persist under allowed movement.

4. **Is a visually accurate sketch proof?** No.

5. **What is 5²+12²?** 169, so hypotenuse is 13.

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

On graph paper draw coordinates and mark lengths; use Pythagorean arithmetic to verify independently. Do not claim real GeoGebra proficiency from paper alone.

Use readable written alternatives to any diagrams and permit oral or assistive explanation. Check competence against the task rather than the learner's accent, disability or device ownership.

## 16. Next learning step and editorial verification

**Authored prerequisites:** [MAT01](MAT01.md), [F05](F05.md)  
**Official vendor/resource guidance:** https://www.geogebra.org/geometry  
**Curriculum map:** [Tutorial graph](../tutorial%20graph.md) · **Checklist:** [TODO](../TODO.md)

- [x] Complete sample, diagram, guided steps, practice variation, assessment, answers and safety guidance written.
- [ ] Executed on an actual named tool/version and checked for interface differences.
- [ ] Novice classroom run-through and independent accessibility evaluation.
- [ ] Formal course/content reviewer sign-off.

**Verification boundary:** This document is written educational material, not a claim of real software execution.
