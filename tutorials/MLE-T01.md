# MLE-T01: scikit-learn: Run a Leakage-Safe Baseline and Classifier

**Module ID:** MLE-T01  
**Track:** MLE practical machine-learning software · Level 4  
**Prerequisites:** [MLE02](MLE02.md), [MLE03](MLE03.md), [DSC01](DSC01.md)  
**Outcome:** Run or plan a baseline-versus-model comparison on non-sensitive teaching data with valid evaluation.  
**Expected duration:** 4–6 hours  
**Access:** Free Python library or free visual desktop workflow; paper alternative when hardware unavailable.  
**Status:** Authored practical lab; external execution and beginner classroom validation pending.  
**Safety:** Built-in public teaching data only; no actual personal profiling or high-stakes predictions.

## 1. What will you create?

An inspectable experiment with a baseline, a model, explicit evaluation set and a clear explanation of errors. An actual saved script/workflow and test output are required to claim practical software mastery.

## 2. Diagram

~~~mermaid
flowchart TD
 A[Load built-in Iris]-->B[Stratified dev/test split]
 B-->C[Stratified train/validation]
 C-->D[Fit Dummy and Pipeline]
 D-->E[Select by validation]
 E-->F[Refit on development]
 F-->G[One final test measurement]
~~~

**Text alternative:** Begin with an allowed sample dataset; compare a simple baseline to a model under appropriate training/evaluation separation; read the results and explain what they do not justify.

## 3. Guided software walkthrough from zero

1. Use an authorized local Python 3 environment with scikit-learn installed from trusted package sources; package/version must be recorded. If installation fails or a lab computer is unavailable, use paper classification exercises rather than inventing a run.
2. Create a clean practice folder and file iris_training_lab.py in a code editor. The dataset is a public bundled teaching dataset about flower features, **not real learners or patients**.
3. Run the following complete self-contained script using python iris_training_lab.py (or py on a Windows setup that uses the Python launcher):

~~~python
from sklearn.base import clone
from sklearn.datasets import load_iris
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_iris(return_X_y=True)
X_dev, X_test, y_dev, y_test = train_test_split(
    X, y, test_size=0.20, stratify=y, random_state=42
)
X_train, X_val, y_train, y_val = train_test_split(
    X_dev, y_dev, test_size=0.25, stratify=y_dev, random_state=42
)
print("train/val/test:", len(y_train), len(y_val), len(y_test))

candidates = {
    "dummy": DummyClassifier(strategy="most_frequent"),
    "scaled_logreg": make_pipeline(
        StandardScaler(), LogisticRegression(max_iter=500, random_state=42)
    ),
}
scores = {}
for name, model in candidates.items():
    model.fit(X_train, y_train)
    scores[name] = accuracy_score(y_val, model.predict(X_val))
    print("validation", name, round(scores[name], 3))

chosen = max(scores, key=scores.get)
final_model = clone(candidates[chosen])
final_model.fit(X_dev, y_dev)
pred = final_model.predict(X_test)
print("selected:", chosen)
print("test accuracy:", round(accuracy_score(y_test, pred), 3))
print("test confusion matrix:")
print(confusion_matrix(y_test, pred))
~~~

4. Explain why there are **90 training, 30 validation and 30 test** examples: 150 total; 20% locked test=30; 25% of the remaining 120 held for validation=30; train=90.
5. Compare the dummy majority rule with standardized logistic regression on validation data. The exact scores are produced by the installed package, not by the tutorial author, so record **observed** outputs.
6. Note that StandardScaler is inside make_pipeline. It is fitted only to each training split when model.fit runs, and later re-fitted on full development set before the **single** final test.
7. Explain why the final 30 test examples must not be used to select hyperparameters after inspecting results. Changing choices based on test would invalidate the untouched evaluation claim.
8. Inspect confusion matrix axes. In scikit-learn, rows are actual classes, columns predicted classes by default; sum of all cells must equal 30 in this setup.
9. Change candidate baseline to DummyClassifier(strategy="stratified", random_state=42) only as a separate practice experiment; report why comparing it on validation is not equivalent to better field reliability.
10. Save source script, package version, run output and a short explanation of the dataset's limited real-world relevance. Never deploy a classifier to make high-impact decisions on people from this exercise.

## 4. Worked guided change

Before code execution calculate expected split sizes. If you instead want 70/15/15 proportions, describe the two sequential split percentages needed and why stratification may not guarantee perfect class counts in tiny datasets.

## 5. Independent task

Modify the local lab by comparing a scaled logistic regression with a DecisionTreeClassifier(max_depth=3, random_state=42), still against dummy baseline. Use validation only to choose, refit on X_dev, report test once with actual observed output; if unrun, submit correct code changes and label unexecuted.

**Deliver:** Actual source/script or saved Orange workflow if run, package/version and evaluation output, leakage notes, model answer and genuine PASS/FAIL/NOT RUN status. Paper-only plan is theoretical.

## 6. Answer key and evaluation

Split sizes 90/30/30. The true observed accuracy depends on execution/library; do not invent a fixed value. Legitimate evidence includes saved script, version, per-model validation results, model chosen and untouched test confusion matrix.

## 7. Troubleshooting and safe recovery

ModuleNotFoundError → install scikit-learn in authorized environment or paper route; data scaling applied before split → move into Pipeline; accuracy differs from guide → check package and seed; test repeatedly tuned → create a new honest holdout; count confusion cells not 30 → inspect split and matrix.

## 8. Five review questions and answers

Why dummy baseline? Reference result. Why Pipeline? Fit transform on training only. How many test rows? 30. Does 100% training score certify new data? No. When evaluate final test? After selecting model.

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

**Next:** [MLE-T02](MLE-T02.md) (authored Orange Data Mining tutorial)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official tool reference:** https://scikit-learn.org/stable/common_pitfalls

**Author verification:** Source code and UI directions are authored teaching material. They are not claims of actual model training without separately recorded execution.

## Local example execution check (2026-10-20)

The provided Python example was executed once in a separate local Python environment with **scikit-learn 1.8.0** using its bundled Iris data (no live student data). Actual observed output:

~~~text
train/val/test: 90 30 30
validation dummy 0.333
validation scaled_logreg 0.933
selected scaled_logreg
test accuracy 0.933
[[10  0  0]
 [ 0  9  1]
 [ 0  1  9]]
~~~

This confirms the sample script's basic execution for this environment, **not** compatibility with every learner's device, real-world performance, independent audit, or novice classroom success. Re-run in each supported environment and retain an honest environment-specific test record.
