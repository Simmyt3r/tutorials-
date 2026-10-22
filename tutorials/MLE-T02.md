# MLE-T02: Orange Data Mining: Visual Classification and Confusion Matrix

**Module ID:** MLE-T02  
**Track:** MLE practical machine-learning software · Level 4  
**Prerequisites:** [MLE02](MLE02.md), [MLE04](MLE04.md)  
**Outcome:** Run or plan a baseline-versus-model comparison on non-sensitive teaching data with valid evaluation.  
**Expected duration:** 4–6 hours  
**Access:** Free Python library or free visual desktop workflow; paper alternative when hardware unavailable.  
**Status:** Authored practical lab; external execution and beginner classroom validation pending.  
**Safety:** Built-in public teaching data only; no actual personal profiling or high-stakes predictions.

## 1. What will you create?

An inspectable experiment with a baseline, a model, explicit evaluation set and a clear explanation of errors. An actual saved script/workflow and test output are required to claim practical software mastery.

## 2. Diagram

~~~mermaid
flowchart LR
 A[Built-in Iris data]-->B[Data Table inspection]
 B-->C[Baseline and model learners]
 C-->D[Test and Score CV]
 D-->E[Confusion Matrix]
 E-->F[Explain class errors]
~~~

**Text alternative:** Begin with an allowed sample dataset; compare a simple baseline to a model under appropriate training/evaluation separation; read the results and explain what they do not justify.

## 3. Guided software walkthrough from zero

1. Install the authorized current Orange Data Mining desktop application using the official installer if supported. Orange's widget canvas does not require writing Python code for this exercise.
2. Create a new workflow named Iris Classification Practice. Find Datasets widget or File widget, choose bundled Iris dataset (public teaching data about plants, not personal data).
3. Connect Datasets/File → Data Table. Inspect that dataset has **150 flower samples** and species target with three classes; exact widget metadata display depends on Orange version.
4. Place two learner widgets, Constant (baseline) and Logistic Regression. Connect the learner outputs to **Test and Score** learner inputs. Connect the dataset to Test and Score Data input.
5. In Test and Score select an appropriate **cross-validation** method for introductory comparison; choose consistent fold settings, record whether stratification/shuffle are selected if offered. Avoid using leave-one-out for huge datasets and avoid claiming CV folds form one single untouched test.
6. Inspect evaluation table: classification accuracy (CA), precision/recall/F1 or AUC where defined. Do **not** guess values; record actual Orange output only if run.
7. Connect Test and Score's Evaluation Results output to **Confusion Matrix**. Orange's confusion matrix shows actual class on rows and predicted class on columns for supported displays. Verify orientation with widget labels before describing specific cells.
8. Choose Logistic Regression in Confusion Matrix and identify at least two classes where predictions are mixed up. Inspect totals rather than treating one wrong plant as a moral judgment.
9. Learn leakage: if preprocessing is required, supply it within the cross-validation training context using an appropriate Preprocess → Test and Score Preprocessor connection when available. Transforming the full dataset with learned statistics **before** CV may leak holdout-fold information.
10. Save workflow (Orange file) and a short text report with data source, learner choices, validation method, measures, observed output and limitations. Reopen workflow to ensure connections persist.
11. Create a second experiment replacing Logistic Regression with Tree, keeping the same evaluation method; compare actual results if run.
12. If Orange cannot be installed, draw the six-widget graph on paper, write expected connections, and manually evaluate MLE02's 20-case confusion-matrix example. Label GUI operation NOT RUN.

## 4. Worked guided change

A 3-class confusion matrix has diagonal counts 12, 15, 13 and five off-diagonal mistakes. Calculate accuracy=40/45≈88.9%, assuming total of 45 cases. Explain why this is illustrative, not an Orange result.

## 5. Independent task

Create an Orange workflow with Iris data, Constant, Tree and Logistic Regression, Test and Score and Confusion Matrix. Describe how many learners are compared, record actual or NOT RUN metrics and explain one common error and a preprocessing leakage control.

**Deliver:** Actual source/script or saved Orange workflow if run, package/version and evaluation output, leakage notes, model answer and genuine PASS/FAIL/NOT RUN status. Paper-only plan is theoretical.

## 6. Answer key and evaluation

A useful workflow contains one data source, separate baseline/model learners, consistent evaluation, and a confusion matrix. Toy matrix 40 correct of 45 ≈88.9%; this is not a measured Iris score. Do not certify GUI completion without a saved actual workflow.

## 7. Troubleshooting and safe recovery

No Test and Score learner connection → connect learners' Learner output; confusion widget empty → connect Evaluation Results; preprocessing all rows before CV → move fitting inside folds; dataset target missing → inspect File/Select Columns; Orange unavailable → paper graph with no fabricated scores.

## 8. Five review questions and answers

What is Constant? Baseline learner. What is Test and Score? Evaluator. Confusion Matrix input comes from? Evaluation Results. Why keep preprocessing inside folds? Prevent leakage. Does a screenshot from another tutorial prove your model ran? No.

## 9. Grading rubric

| Criterion | Points |
| --- | ---: |
| Tool concept and safe setup | 5 |
| Guided exercise or clearly marked plan | 5 |
| Independent changed-data attempt | 5 |
| Valid baseline/evaluation and observed output | 5 |
| Leakage/error recovery | 5 |
| Ethics, limits and explanation | 5 |
| **Total** | **30** |

**Suggested threshold:** 24/30 with mandatory distinction between execution and simulation.

## 10. Accessible and offline fallback

If no computer can execute the workflow, draw the model-validation diagram, calculate a toy confusion matrix by hand and explain expected train/test behavior. This route teaches reasoning, not hands-on tool operation.

## 11. References and next lesson

**Next:** [MLE-T03: KNIME Analytics Platform](MLE-T03.md) (authored; software execution and novice review pending).  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official tool reference:** https://orangedatamining.com/widget-catalog/evaluate/testandscore/

**Author verification:** Source code and UI directions are authored teaching material. They are not claims of actual model training without separately recorded execution.
