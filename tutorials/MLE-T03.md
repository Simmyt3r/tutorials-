# MLE-T03: KNIME: Build a Visual Data Preparation and Classification Workflow

**Module ID:** MLE-T03  
**Pathway:** Machine Learning tools · Level 4  
**Prerequisites:** [MLE02](MLE02.md), [MLE03](MLE03.md)  
**Outcome:** Explain, perform or accurately simulate the named beginner task and evaluate its limits.  
**Time:** 3–6 hours  
**Status:** Authored Markdown, not yet novice-tested or generally platform-verified.

## 1. What will we learn?

This exercise uses invented non-sensitive records. Learners start with familiar tasks, examine the output and retain a clear distinction between actual software execution and a paper design.

## 2. Diagram

~~~mermaid
flowchart LR
 A[Create fictional CSV]-->B[CSV Reader]
 B-->C[Partitioning]
 C-->D[Decision Tree Learner]
 D-->E[Predictor]
 E-->F[Scorer and baseline]
~~~

**Text alternative:** Begin with permitted inputs and a clear user goal, carry out steps in order, check actual result, handle errors and document unresolved issues.

## 3. Terms in plain language

Node is a configurable workflow step. Port connects compatible data/model outputs. Partitioning separates training/test data. A learner fits a model, predictor applies it, scorer checks predictions. A baseline gives a reference before claiming improvement.

## 4. Guided real-tool or simulated practical

1. Install official KNIME Analytics Platform only on a compatible authorized PC. Open a disposable training workflow named Practice Materials. Do not connect any real student database.
2. Prepare a practice CSV in a plain text editor, saved as materials.csv, with 12 made-up records:

~~~csv
id,pages,kind,selected
A,2,notes,yes
B,4,notes,yes
C,10,project,no
D,12,project,no
E,3,notes,yes
F,9,project,no
G,2,notes,yes
H,11,project,no
I,5,notes,yes
J,8,project,no
K,3,notes,yes
L,10,project,no
~~~

3. Add and configure CSV Reader. Verify columns and 12 imported rows. Check pages is numeric and selected is categorical, and do not use id as a predictive feature.
4. Add Partitioning after Reader. Use 75% train and 25% held out test; this means 9 training and 3 test cases. Record random seed, class balance and whether your installed version offers stratification. This tiny test is an exercise, not defensible field evaluation.
5. Add Decision Tree Learner, set target to selected, and connect only the training partition. Add Decision Tree Predictor with trained model plus holdout partition.
6. Connect Predictor output to Scorer. Verify confusion-matrix total equals three holdout records, and note the meanings of actual and predicted classes.
7. Build a simple majority-class baseline using training labels only, using an available constant-value/aggregation node approach or paper calculation; compare baseline against the **same** holdout. Never choose the best model by repeatedly testing the holdout.
8. Explain leakage: including selected in input predictors, or using after-download fields to predict a download, invalidates the task. If preprocessing learns values, fit them using training data only.
9. Save and reopen your KNIME workflow, record app version, node connections, settings, actual results or NOT RUN. No exact accuracy is promised for this tiny randomly split dataset.

## 5. Guided variation

Plan a new 8-training/4-test split. Compute proportions 66.7%/33.3% and explain why tiny accuracy estimates vary sharply.

## 6. Independent assignment

Create a different 12-row synthetic document table and a KNIME plan/workflow with CSV Reader, Partitioning, a baseline, Tree Learner, Predictor, Scorer and leakage notes. Supply actual outcome if executed or explicitly label NOT RUN.

**Hand in:** Source or annotated plan, output/expected output, privacy notes and a table of test ID, steps, expected, observed, PASS/FAIL/NOT RUN.

## 7. Worked answer and correctness criteria

Nine plus three equals twelve. The Scorer confusion matrix on a three-row holdout must sum to three. No heldout accuracy is established unless the actual split and run are recorded.

## 8. Common issues and repairs

Reader imports one column: inspect delimiter. Node port connection fails: check port types. Target absent: inspect column selection. Scorer total wrong: inspect partition wiring. Perfect fit: investigate leakage.

## 9. Questions with answers

How many training rows? Nine. What is a workflow node? Configurable action. What is a baseline? Reference predictor. Is three-row test trustworthy for deployment? No. Where does target go? As the label, not a predictor.

## 10. Assessment rubric

| Category | Marks |
| --- | ---: |
| Understand the problem | 5 |
| Guided attempt or labelled simulation | 5 |
| Independent changed-data task | 5 |
| Correct output/verification | 5 |
| Troubleshooting and risk handling | 5 |
| Clear accessibility and privacy practice | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. Software proficiency requires demonstrated actual operation; simulated plans alone are not evidence of execution.

## 11. Offline and accessibility fallback

Use printed data, labelled diagrams, keyboard alternatives and a simple calculator. If a tool is unavailable, label those tasks NOT RUN and explain expected result without fabricating screenshots.

## 12. Next lesson and sources

**Next:** [MOB01](MOB01.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://www.knime.com/getting-started-guide/

**Editorial QA:** Written materials have not been assessed with independent new learners or certified as deployment-ready.
